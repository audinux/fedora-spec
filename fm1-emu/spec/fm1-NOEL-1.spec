# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-NOEL-1.webp

Name: fm1-NOEL-1
Version: 0.5
Release: 1%{?dist}
Summary: Thirty-three Christmas carols, thirteen of them German, with melody and accompaniment. Sing along: a 3-2-1 count-in gives you the first note. Play along: the melody lights up on the keys. Five sounds, tempo, key and echo, and snow on the screen. Plays through a Bluetooth speaker or headphones too…
License: MPL-2.0
URL: https://github.com/fabianv78/noel1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/noel1-0.5.fwsc

%description
Thirty-three Christmas carols, thirteen of them German, with melody and accompaniment. Sing along: a 3-2-1 count-in gives you the first note. Play along: the melody lights up on the keys. Five sounds, tempo, key and echo, and snow on the screen. Plays through a Bluetooth speaker or headphones too…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.5-1
- update to Wed Dec 30 2026-1