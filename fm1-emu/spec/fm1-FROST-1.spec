# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FROST-1.webp

Name: fm1-FROST-1
Version: 1.0.1
Release: 1%{?dist}
Summary: Press PLAY and the frost sets in. A black metal groovebox that writes its own songs: riffs, blast beats, bass and atmosphere in seven styles from raw to dungeon synth. Steer intensity, tempo and lo-fi, hold a key for tremolo riffs, play 19 effects.
License: MPL-2.0
URL: https://github.com/DoctorHobel/frost-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/frost1-1.0.1.fwsc

%description
Press PLAY and the frost sets in. A black metal groovebox that writes its own songs: riffs, blast beats, bass and atmosphere in seven styles from raw to dungeon synth. Steer intensity, tempo and lo-fi, hold a key for tremolo riffs, play 19 effects.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to Wed Dec 30 2026-1