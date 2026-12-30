# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-EMPTY32.webp

Name: fm1-EMPTY32
Version: 1.0
Release: 1%{?dist}
Summary: Standalone clean-room Roland MT-32 and GM/GS (SC-55-style) MIDI sound module. Dual-core LA, struck-string, formant, and compact sample synthesis with USB-MIDI, TRS MIDI IN, USB audio, playable keyboard, reverb/chorus, and automatic SysEx mode switching.
License: GPL-2.0
URL: https://github.com/msaarna/empty32
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/empty32-1.0.fwsc

%description
Standalone clean-room Roland MT-32 and GM/GS (SC-55-style) MIDI sound module. Dual-core LA, struck-string, formant, and compact sample synthesis with USB-MIDI, TRS MIDI IN, USB audio, playable keyboard, reverb/chorus, and automatic SysEx mode switching.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Wed Dec 30 2026-1