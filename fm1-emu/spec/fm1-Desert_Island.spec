# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-Desert_Island.webp

Name: fm1-Desert_Island
Version: 1.0
Release: 1.beta2%{?dist}
Summary: A pocket songwriting instrument for the FM-1: chords on the 11 top-row keys, a lead that follows them on the lower keys, 11 saved songs. 48 sounds, from sampled Mellotron tapes to tonewheel organs, CZ-style phase-distortion synths and analog pads, with chorus, tremolo, delay and reverb.
License: GPL-3.0
URL: https://github.com/kgillis1992/desert-island
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/desertisland-1.0-beta2.fwsc

%description
A pocket songwriting instrument for the FM-1: chords on the 11 top-row keys, a lead that follows them on the lower keys, 11 saved songs. 48 sounds, from sampled Mellotron tapes to tonewheel organs, CZ-style phase-distortion synths and analog pads, with chorus, tremolo, delay and reverb.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1.beta2
- update to Thu Dec 17 2026-1