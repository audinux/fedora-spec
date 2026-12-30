# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-DWGS-8000.webp

Name: fm1-DWGS-8000
Version: 1.2.0
Release: 1%{?dist}
Summary: An eight-voice DWGS synthesizer after the Korg DW-8000: 512 programs of its own, each able to keep its arpeggio, sequence, chords and tempo, and Ableton Link over Wi-Fi. It plays at once on waves of its own, or on your own DW-8000's ROMs; its page edits every parameter and installs the banks.
License: GPL-3.0
URL: https://github.com/fredconte-code/dwgs-8000
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/dwgs8000-1.2.0.fwsc

%description
An eight-voice DWGS synthesizer after the Korg DW-8000: 512 programs of its own, each able to keep its arpeggio, sequence, chords and tempo, and Ableton Link over Wi-Fi. It plays at once on waves of its own, or on your own DW-8000's ROMs; its page edits every parameter and installs the banks.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.0-1
- update to Wed Dec 30 2026-1