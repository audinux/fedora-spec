# Status: active
# Tag: Firmware, Tracker
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-BAILE.webp

Name: fm1-BAILE
Version: 0.4
Release: 1%{?dist}
Summary: A Brazilian funk tracker: tamborzao, Volt Mix, 150, mandelao and brega funk. Eight synthesised baile kits, six breaks to chop, an 808 bass with glides, tools that write each kit's funk, funk grooves and 64 live effects. In Portuguese, English or Spanish.
License: GPL-3.0
URL: https://github.com/saulofilho/baile-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/baile-0.4.fwsc

%description
A Brazilian funk tracker: tamborzao, Volt Mix, 150, mandelao and brega funk. Eight synthesised baile kits, six breaks to chop, an 808 bass with glides, tools that write each kit's funk, funk grooves and 64 live effects. In Portuguese, English or Spanish.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4-1
- update to Wed Dec 30 2026-1