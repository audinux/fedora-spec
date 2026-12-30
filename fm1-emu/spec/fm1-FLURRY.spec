# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FLURRY.webp

Name: fm1-FLURRY
Version: 1.0
Release: 1%{?dist}
Summary: A Christmas music box for snowy nights. Snow falls over a cabin, a town or a city, and each flake that lands plays a note on the beat. Twelve kinds of winter weather, six carol scales from Jingle Bells to Silent Night, sleigh bells, wind chimes and footsteps in the snow.
License: GPL-3.0
URL: https://github.com/substatica/flurry-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/flurry-1.0.fwsc

%description
A Christmas music box for snowy nights. Snow falls over a cabin, a town or a city, and each flake that lands plays a note on the beat. Twelve kinds of winter weather, six carol scales from Jingle Bells to Silent Night, sleigh bells, wind chimes and footsteps in the snow.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Wed Dec 30 2026-1