# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-DWGS-8000.webp

Name: fm1-DWGS-8000
Version: 1.1.1
Release: 1%{?dist}
Summary: An eight-voice DWGS synthesizer after the Korg DW-8000: 512 programs of its own in eight banks, an arpeggiator, a Euclidean sequencer, chord mode and Ableton Link over Wi-Fi. It plays at once on waves of its own, or on your own DW-8000's ROMs; its page edits every parameter and installs the banks.
License: GPL-3.0
URL: https://github.com/fredconte-code/dwgs-8000
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/dwgs8000-1.1.1.fwsc

%description
An eight-voice DWGS synthesizer after the Korg DW-8000: 512 programs of its own in eight banks, an arpeggiator, a Euclidean sequencer, chord mode and Ableton Link over Wi-Fi. It plays at once on waves of its own, or on your own DW-8000's ROMs; its page edits every parameter and installs the banks.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.1-1
- update to Thu Dec 17 2026-1