# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-Dinghy
Version: 0.6.1
Release: 1%{?dist}
Summary: Your base for your own FM-1 or SMK-37 firmware: updates, USB rescue, MIDI over USB and TRS, USB audio, screen and storage done, plus OberVave's basics: MIDI clock sync, channel, bend, sustain, tempo, FM-1 Mirror, backup, VIBE LINK. A 4-voice sine on top, tests and CI. Fork it, replace the sine.
License: GPL-3.0
URL: https://github.com/zvenson/dinghy
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/dinghy-0.6.1.fwsc

%description
Your base for your own FM-1 or SMK-37 firmware: updates, USB rescue, MIDI over USB and TRS, USB audio, screen and storage done, plus OberVave's basics: MIDI clock sync, channel, bend, sustain, tempo, FM-1 Mirror, backup, VIBE LINK. A 4-voice sine on top, tests and CI. Fork it, replace the sine.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6.1-1
- update to Thu Dec 17 2026-1