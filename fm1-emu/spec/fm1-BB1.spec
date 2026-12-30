# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-BB1.webp

Name: fm1-BB1
Version: 2.4
Release: 1%{?dist}
Summary: Two drum machines, sampled classics, a synthesised 808 and Dillo acid bass—our armadillo with the low end. Capture what just happened, recall song FX, edit live and send the mix over USB.
License: GPL-3.0
URL: https://github.com/TexasRADIO/bb1-firmware
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/bb1-2.4.fwsc

%description
Two drum machines, sampled classics, a synthesised 808 and Dillo acid bass—our armadillo with the low end. Capture what just happened, recall song FX, edit live and send the mix over USB.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.4-1
- update to Wed Dec 30 2026-1