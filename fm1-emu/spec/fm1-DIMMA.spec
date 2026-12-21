# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-DIMMA.webp

Name: fm1-DIMMA
Version: 0.8
Release: 1%{?dist}
Summary: Generative dark ambient that plays by itself: a loop of chords in your key that plays a little differently on every pass, and a sound that climbs from a dark drone to a wide peak and falls away. No drums. Listen to it as it is, play a lead on the keys, or play guitar over it.
License: MPL-2.0
URL: https://github.com/psjostrom/dimma
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/dimma-0.8.fwsc

%description
Generative dark ambient that plays by itself: a loop of chords in your key that plays a little differently on every pass, and a sound that climbs from a dark drone to a wide peak and falls away. No drums. Listen to it as it is, play a lead on the keys, or play guitar over it.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 21 2026 Yann Collette <ycollette.nospam@free.fr> - 0.8-1
- update to Mon Dec 21 2026-1