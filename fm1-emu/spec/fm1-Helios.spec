# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-Helios
Version: 0.9
Release: 1%{?dist}
Summary: A live synth with one fat, paraphonic voice: two oscillators with hard sync, a resonant ladder filter, two envelopes, an LFO, chorus, phaser and tremolo, a lo-fi echo you can throw into self-oscillation and a warm hall. On the screen a gold sun moves with the sound.
License: GPL-3.0
URL: https://github.com/starmojo/Helios
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/helios-0.9.fwsc

%description
A live synth with one fat, paraphonic voice: two oscillators with hard sync, a resonant ladder filter, two envelopes, an LFO, chorus, phaser and tremolo, a lo-fi echo you can throw into self-oscillation and a warm hall. On the screen a gold sun moves with the sound.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9-1
- update to Mon Dec 14 2026-1