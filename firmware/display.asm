; New example for proposed 8255A lower-lane I/O map, not original code.
BITS 16
CPU 8086
ORG 0
start:
    cli
    cld
    mov dx, 0x0086
    mov al, 0x80
    out dx, al
    mov dx, 0x0080
    mov al, 0x3f
    out dx, al
.loop:
    jmp short .loop

times 0x3ff0-($-$$) db 0xff
    jmp 0xfc00:0x0000
times 0x4000-($-$$) db 0xff
