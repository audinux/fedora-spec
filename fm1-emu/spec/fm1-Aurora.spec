# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Aurora.webp

Name: fm1-Aurora
Version: 1.4
Release: 1%{?dist}
Summary: Generative ambient that plays by itself and never quite repeats: pads move through chords and return to a motif, bells play phrases of it, and the piece drifts through moods and keys over a drone, wind and a huge reverb. Play pads, bells or a real choir on the keys, under an aurora.
License: GPL-3.0
URL: https://github.com/andrewdamelio/aurora-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/aurora-1.4.fwsc

%description
Generative ambient that plays by itself and never quite repeats: pads move through chords and return to a motif, bells play phrases of it, and the piece drifts through moods and keys over a drone, wind and a huge reverb. Play pads, bells or a real choir on the keys, under an aurora.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4-1
- update to Wed Dec 30 2026-1