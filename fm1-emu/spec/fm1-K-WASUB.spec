# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-K-WASUB
Version: 1.2.17b
Release: 1%{?dist}
Summary: Serum-like synth. Built for modern basses (DnB, dubstep, dub, techno) and more: plucks, keys, guitars, pads. Two of nine engines play together, the keys change the wobble live, one button puts an LFO on anything. GROOVE makes a beat and a bassline in a few turns; MUTATE finds new sounds.
License: GPL-3.0
URL: https://github.com/Guizmoh/K-WASUB_Firmware_for_FM1/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/kwasub-1.2.17b.fwsc

%description
Serum-like synth. Built for modern basses (DnB, dubstep, dub, techno) and more: plucks, keys, guitars, pads. Two of nine engines play together, the keys change the wobble live, one button puts an LFO on anything. GROOVE makes a beat and a bassline in a few turns; MUTATE finds new sounds.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.17b-1
- update to Mon Dec 14 2026-1