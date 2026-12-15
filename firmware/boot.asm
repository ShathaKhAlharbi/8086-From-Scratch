; New illustrative firmware for proposed FC000h–FFFFFh ROM window.
; NASM: nasm -f bin firmware/boot.asm -o boot_rom.bin
BITS 16
CPU 8086
ORG 0
start:
    cli
    cld
.loop:
    jmp short .loop

times 0x3ff0-($-$$) db 0xff
    jmp 0xfc00:0x0000
times 0x4000-($-$$) db 0xff
