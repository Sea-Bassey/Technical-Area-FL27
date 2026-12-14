; ML event recorder: the stub that sits in front of the game's "leave this screen with result <name>" routine
; (FL_2027.exe RVA 0xE42E60: rcx = the screen, dl = a flag, r8 = the name as a C string or null).
; It copies the name, the screen's class (its vtable) and the flag into a ring of 64 records and then
; runs the 15 bytes it replaced (or hands over to another mod's stub for the same routine, see next). It changes no register the routine can see and calls nothing.
;
; Cave layout (one 0x1400 block):
;   0x000 u64  resume    address of the routine + 15
;   0x008 4    magic     "MLER"
;   0x00C u32  enabled   1 = record
;   0x010 u32  count     records written since the cave was made (the next sequence number)
;   0x018 u64  next      where the stub goes when it has recorded: its own tail, or another mod's stub for this routine
;   0x020 u64  tail      the address of the tail, so that other mod can put it back
;   0x100      code      this stub
;   0x400      ring      64 records of 64 bytes: u64 vtable, u64 the screen object, u8 flag, 3 pad, u32 sequence, 40 name (NUL padded)
bits 64
default rel
org 0x100
stub:
    cmp   dword [rel enabled], 1
    jne   done
    test  r8, r8
    jz    done
    test  rcx, rcx
    jz    done
    push  rax
    push  rbx
    push  rsi
    push  rdi
    mov   eax, 1
    lock xadd dword [rel count], eax     ; eax = this record's sequence number
    mov   ebx, eax
    and   ebx, 63
    shl   ebx, 6                         ; x 64
    lea   rdi, [rel ring]
    add   rdi, rbx
    mov   rsi, [rcx]
    mov   [rdi], rsi
    mov   [rdi + 8], rcx
    mov   [rdi + 16], dl
    mov   [rdi + 20], eax
    xor   ebx, ebx
copy:                                    ; printable bytes only, 39 at most, then a NUL
    mov   al, [r8 + rbx]
    cmp   al, 0x20
    jb    stop
    cmp   al, 0x7E
    ja    stop
    mov   [rdi + 24 + rbx], al
    inc   ebx
    cmp   ebx, 39
    jb    copy
stop:
    mov   byte [rdi + 24 + rbx], 0
    pop   rdi
    pop   rsi
    pop   rbx
    pop   rax
done:
    jmp   qword [rel next]               ; our own tail, unless another mod has asked to come next (it then replays the bytes itself)
tail:
    push  rdi                            ; the 15 bytes this stub replaced
    sub   rsp, 0x60
    mov   qword [rsp + 0x28], -2
    jmp   qword [rel resume]
