# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-COMPOSER.webp

Name: fm1-COMPOSER
Version: 2.0.3
Release: 1%{?dist}
Summary: Compose whole songs on the FM-1: pick one of 18 styles and a length, and it writes drums, bass, chords, lead and more, as a loop or a full song with intro, chorus and outro. Morph it while it plays, ask for a new take, let it sing. 204 sounds, drones too. COMPOSER Studio in a browser writes more.
License: GPL-3.0
URL: https://github.com/cindulasai/fm1-composer
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/composer-2.0.3.fwsc

%description
Compose whole songs on the FM-1: pick one of 18 styles and a length, and it writes drums, bass, chords, lead and more, as a loop or a full song with intro, chorus and outro. Morph it while it plays, ask for a new take, let it sing. 204 sounds, drones too. COMPOSER Studio in a browser writes more.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.3-1
- update to Thu Dec 17 2026-1