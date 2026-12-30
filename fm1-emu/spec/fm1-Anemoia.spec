# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Anemoia.webp

Name: fm1-Anemoia
Version: 2.4
Release: 1%{?dist}
Summary: A generative groovebox: four tracks in one scale, each playing its steps or a generator (TURING, MARKOV, TREE, EUCLID, ATLAS, BALLS, CHORDS, ANSWER) that keeps evolving. SUB, CHIP, FM and drum kits on 12 voices, reverb, tape delay, ducking, LFOs, automation, punch-in, and a pixel-art sunset.
License: GPL-3.0
URL: https://github.com/HijolGit/Anemoia
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/anemoa-2.4.fwsc

%description
A generative groovebox: four tracks in one scale, each playing its steps or a generator (TURING, MARKOV, TREE, EUCLID, ATLAS, BALLS, CHORDS, ANSWER) that keeps evolving. SUB, CHIP, FM and drum kits on 12 voices, reverb, tape delay, ducking, LFOs, automation, punch-in, and a pixel-art sunset.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.4-1
- update to Wed Dec 30 2026-1