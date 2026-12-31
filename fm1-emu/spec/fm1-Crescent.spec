# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Crescent.webp

Name: fm1-Crescent
Version: 3.0.0
Release: 1%{?dist}
Summary: 4-voice generative poly synth & granular sampler: 31 engines (Swarmz, Riftia, Dryads/Tryads, Rains, 24 Plaits, Rings, 4-mode Sampler), 14 microtonal scales, Costeria, Raintree, Marbles, Turing, Parch & 64-step P-Locks into dual 120 KB stereo FX (Clouds, Beads, Tape Delay, Sap & Bark).
License: MPL-2.0
URL: https://github.com/dr-saff/crescent
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/crescent-3.0.0.fwsc

%description
4-voice generative poly synth & granular sampler: 31 engines (Swarmz, Riftia, Dryads/Tryads, Rains, 24 Plaits, Rings, 4-mode Sampler), 14 microtonal scales, Costeria, Raintree, Marbles, Turing, Parch & 64-step P-Locks into dual 120 KB stereo FX (Clouds, Beads, Tape Delay, Sap & Bark).

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 3.0.0-1
- update to Thu Dec 31 2026-1