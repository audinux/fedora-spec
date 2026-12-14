# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-Modular_One
Version: 0.4.3-beta
Release: 1%{?dist}
Summary: Modular One turns the FM-1 into a small film-scoring instrument: the sounds of the Modular Town plugin, a Game Boy green screen with a town that lives by day and night, a tape recorder with a sketchbook that keeps what you play, and a MIDI player. Simple and musical, made by a composer.
License: GPL-3.0
URL: https://github.com/bunglesociety/modular-one
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/modularone-0.4.3-beta.fwsc

%description
Modular One turns the FM-1 into a small film-scoring instrument: the sounds of the Modular Town plugin, a Game Boy green screen with a town that lives by day and night, a tape recorder with a sketchbook that keeps what you play, and a MIDI player. Simple and musical, made by a composer.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4.3-beta-1
- update to Mon Dec 14 2026-1