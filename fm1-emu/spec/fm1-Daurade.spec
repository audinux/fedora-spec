# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Daurade.webp

Name: fm1-Daurade
Version: 1.0.1
Release: 1.01d6bd0%{?dist}
Summary: Grooves in chrome: filtered, pumping, robotic. Press PLAY and Daurade plays a filtered loop that opens over sixteen bars, a mix that pumps on every kick, a robot voice singing the hook and crisp drums. Ten styles; steer it with four knobs, drop it, set off a solo or play the lead yourself.
License: GPL-3.0
URL: https://github.com/delirioux/daurade
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/daurade-1.0.1-0bf2076.fwsc

%description
Grooves in chrome: filtered, pumping, robotic. Press PLAY and Daurade plays a filtered loop that opens over sixteen bars, a mix that pumps on every kick, a robot voice singing the hook and crisp drums. Ten styles; steer it with four knobs, drop it, set off a solo or play the lead yourself.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1.01d6bd0
- update to Wed Dec 30 2026-1