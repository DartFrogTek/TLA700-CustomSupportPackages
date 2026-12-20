# TLA700 Custom Support Packages
ISA and PCI Custom Support Packages for TLA700 with TLA software version 4.4.
- 68 Channel ISA minimal bus package. `ISA_Minimal` folder.
- 136 Channel ISA full bus package. `ISA` folder.
- 136 Channel PCI full bus package. `PCI` folder.

No real testing has been done except that each compiles with Visual Studio 6 on Windows 10 and all packages load in TLA software.

The ISA_Minimal is the only one which has been loaded onto an actual TLA7L2 module. Yet to be tested with an actual ISA bus.

## Compiling
If you fancy yourself, you can compile with Visual Studio 6.
- Double click the `ISA.dsw` workspace in the `ISA` folder.
- It will have all three DLL projects loaded. Make whichever project you want active and compile.

## Loading
- I move all files from the compiled debug folder in whichever package you've compiled.
- However you can move just the DLL file. The .tla file needs to be moved as well.
- Place folder/files on the TLA within `C:\Program Files\TLA700\Supports\PROJECTNAME`
Example: `C:\Program Files\TLA700\Supports\ISA_Minimal` contains `ISA_Minimal.dll` and `ISA_Minimal.tla`
	
You should be able to load the package onto a TLA700 module with the Load Module option.

# ISA_Mictor38 and PCI_Mictor38 Interposer boards.
- ISA and PCI interposer boards that allow the use of P6434 probes on ISA and PCI bus.
- Yet to be finalized because I need to ensure the ISA and PCI full bus packages are in working order.
- KiCAD projects.


## Remapped BusAnalyzer ISA16 / PCI32 profiles

The ISA and PCI folders now target the published DartFrogTek [BusAnalyzer](https://github.com/DartFrogTek/BusAnalyzer) acquisition maps, not the older sequential-pod assignments.

- ISA: 88 unique signals, P0 → A, P1 → C, P2 → D.
- PCI: 62 unique signals, P0 → A, P1 → C.
- Both: P0/M5 → CLK:0 (file identifier CK0); use a 136-channel TLA module with standard AMP-numbered P6434 probes.
- ISA_Minimal is unchanged: its two-probe/flying-lead configuration cannot cover the full remapped ISA board.
- Use the per-package BusAnalyzer_Acquisition_Map.csv and BusAnalyzer_Decoder_Groups.csv. The installation guides contain the full updated mappings.

**Installation:** Extract the overlay at the root of this repository, rebuild ISA.dll and PCI.dll using the existing Visual Studio 6 projects, then copy each rebuilt DLL and its matching .tla together to the package folder (as described above). Keep a backup of your original installation. Do not pair old DLLs with the new setup files. Set timing (internal asynchronous) acquisition and verify the sample period, 1.5 V TTL threshold, probe orientation and a known transaction in the actual TLA software before using it. The templates choose 8 ns ISA / 4 ns PCI as candidate timing settings; check the actual clock/rate in the GUI. If the edited TLA file fails to load, recreate the channels and groups in TLA's GUI using the CSVs and save a native setup. The setup format warns against manual editing; these repositories' input .tla files were text-only, but the new files have not been opened in TLA v4.4. No compiled DLLs are supplied.

### Decoder compatibility notes

- ISA: IRQ2/9 is one physical signal (B4), labelled IRQ9. Correct compact DMA group masks and the address group name; retain the existing address/data/control group semantics. The auxiliary signals are captured but not fully decoded. The combined address group uses SA0–19 and LA20–23; LA17–19 remain separately visible. It is not a full timing-aware ISA address reconstruction.
- PCI: remove a nonphysical RESERVED placeholder; place C/BE0–3 at bits 16–19, keep AD[31:0] in its own 32-bit group, and read the full AD group in the decoder. Select 32-bit, 33 MHz operation on this interposer. Additional JTAG, PME#, REQ64# and ACK64# are captured but not protocol-decoded.
- Group definitions are written MSB first, space-separated (as in the existing ISA_Minimal setup). The CSV records the intended LSB-zero packing. Check group bit order in the TLA GUI and verify an asymmetric address/data pattern and individual DMA/IRQ lines. The proprietary DLL callback ABI, existing transaction-state machines, and physical capture are not validated by static checks.

Tektronix P6434 Probe Instructions, Tables 5–6:
https://download.tek.com/manual/070979304.pdf

Run `python verify_bus_analyzer_maps.py` from the repository root for a static consistency check. This does not validate TLA setup loading or the decoder ABI.
