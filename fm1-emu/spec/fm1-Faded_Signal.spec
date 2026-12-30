# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Faded_Signal.webp

Name: fm1-Faded_Signal
Version: 3.7
Release: 1%{?dist}
Summary: A hazy, tape-worn synth inspired by Boards of Canada: 16 voices on two cores, analog, FM and DX engines, 80 sounds plus 8 user slots, a 9-track groovebox (6 drums, 3 synth lanes) with up to 64 steps, per-lane speed and length, 14 drum kits plus your own samples, patterns and songs, an LFO, a…
License: GPL-3.0
URL: https://github.com/aveycole/faded-signal-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fadedsignal-3.7.fwsc

%description
A hazy, tape-worn synth inspired by Boards of Canada: 16 voices on two cores, analog, FM and DX engines, 80 sounds plus 8 user slots, a 9-track groovebox (6 drums, 3 synth lanes) with up to 64 steps, per-lane speed and length, 14 drum kits plus your own samples, patterns and songs, an LFO, a…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 3.7-1
- update to Wed Dec 30 2026-1