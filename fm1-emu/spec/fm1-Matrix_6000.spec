# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Matrix_6000.webp

Name: fm1-Matrix_6000
Version: 1.0.0
Release: 1%{?dist}
Summary: A six-voice synth after the Oberheim Matrix-1000: its own operating system or your OS ROM, the CEM3396 voices and the modulation matrix, 100 sounds of its own, arpeggiator, sequencer, chord mode and Ableton Link. Its page edits it and loads your ROMs and patch files.
License: GPL-3.0
URL: https://github.com/fredconte-code/matrix-6000
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/matrix6000-1.0.0.fwsc

%description
A six-voice synth after the Oberheim Matrix-1000: its own operating system or your OS ROM, the CEM3396 voices and the modulation matrix, 100 sounds of its own, arpeggiator, sequencer, chord mode and Ableton Link. Its page edits it and loads your ROMs and patch files.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1
- update to Wed Dec 30 2026-1