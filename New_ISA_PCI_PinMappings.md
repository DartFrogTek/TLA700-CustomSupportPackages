# ISA Bus:

### Group 1: Data Bus
D0-D7 (Data lines 0-7)

### Group 2: Extended Data Bus
D8-D15 (Data lines 8-15)

### Group 3: Low Address Bus
A0-A7 (Address lines 0-7)

### Group 4: Mid Address Bus
A8-A15 (Address lines 8-15)

### Group 5: High Address Bus
A16-A23 (Address lines 16-23)

### Group 6: Control Signals
ALE (Address Latch Enable)
MEMR, MEMW (Memory Read-Write)
IOR, IOW (I/O Read-Write)
DACK0, DACK1, DACK2 (DMA Acknowledge 0-2)

### Group 7: Interrupt Lines
IRQ3, IRQ4, IRQ5, IRQ6, IRQ7, IRQ9, IRQ10, IRQ11

### Group 8: DRQ
DRQ0, DRQ1, DRQ2, DRQ3, DRQ5, DRQ6, DRQ7

### Group 9: Extended Control
MASTER (Bus Master)
MEMCS16 (Memory 16-bit Chip Select)
IOCS16 (I/O 16-bit Chip Select)
IRQ12, IRQ14, IRQ15
CLK (Clock)
OSC (Oscillator)
REFRESH (Memory Refresh)
RESET
READY


# PCI Bus
### Group 1: Address/Data 0-7 (8 pins)
AD0-AD7 (Multiplexed Address/Data lines 0-7)

### Group 2: Address/Data 8-15 (8 pins)
AD8-AD15 (Multiplexed Address/Data lines 8-15)

### Group 3: Address/Data 16-23 (8 pins)
AD16-AD23 (Multiplexed Address/Data lines 16-23)

### Group 4: Address/Data 24-31 (8 pins)
AD24-AD31 (Multiplexed Address/Data lines 24-31)

### Group 5: Command/Byte Enables (8 pins)
C/BE0#-C/BE3# (Command/Byte Enable 0-3)
FRAME (Cycle Frame)
IRDY (Initiator Ready)
TRDY (Target Ready)
STOP (Stop Transfer)

### Group 6: Interface Control (8 pins)
DEVSEL (Device Select)
IDSEL (Initialization Device Select)
LOCK (Resource Lock)
PERR (Parity Error)
SERR (System Error)
PAR (Parity)
CLK (Clock)
RST (Reset)

### Group 7: Arbitration & Interrupts (8 pins)
REQ (Request Bus)
GNT (Grant Bus)
INTA#, INTB#, INTC#, INTD# (Interrupt A-D)
PME (Power Management Event)