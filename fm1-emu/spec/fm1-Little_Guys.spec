# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Little_Guys.png

Name: fm1-Little_Guys
Version: 1.1.2
Release: 1%{?dist}
Summary: Part virtual pet, part music maker, part beautiful nonsense. You hatch an egg and play it some notes. It eats them, grows up, and sings them back at you. Then it leaves.
License: GPL-3.0
URL: https://github.com/theymightbe/little-guys
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/littleguys-1.1.2.fwsc

%description
Part virtual pet, part music maker, part beautiful nonsense. You hatch an egg and play it some notes. It eats them, grows up, and sings them back at you. Then it leaves.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.2-1
- update to Wed Dec 30 2026-1