# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-REEL-6.webp

Name: fm1-REEL-6
Version: 0.7
Release: 1%{?dist}
Summary: An ambient machine that plays itself, with keys you can also play. Four custom pieces hold six tape loops each: record or grow them, then give each its own sound, envelope, LFO and speed. 24 built-in sounds, 8 you design. Based on AMB-1 by Charles Vestal.
License: MPL-2.0
URL: https://github.com/merlin1974-ui/Reel-6
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/reel6-0.7.fwsc

%description
An ambient machine that plays itself, with keys you can also play. Four custom pieces hold six tape loops each: record or grow them, then give each its own sound, envelope, LFO and speed. 24 built-in sounds, 8 you design. Based on AMB-1 by Charles Vestal.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.7-1
- update to Wed Dec 30 2026-1