# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-EAR-Training.webp

Name: fm1-EAR-Training
Version: 1.0.0
Release: 1%{?dist}
Summary: A sound-matching synth trainer: hear a target sound, rebuild it with the knobs and check your match. 16 lessons and 71 sounds, from single waveforms to classic patches.
License: GPL-3.0
URL: https://github.com/saeen007/EAR-Training
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/eartraining-1.0.0.fwsc

%description
A sound-matching synth trainer: hear a target sound, rebuild it with the knobs and check your match. 16 lessons and 71 sounds, from single waveforms to classic patches.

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