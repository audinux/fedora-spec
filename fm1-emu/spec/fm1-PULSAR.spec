# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-PULSAR.webp

Name: fm1-PULSAR
Version: 1.8.2
Release: 1.pz3%{?dist}
Summary: A drum machine for broken beats. Three real breaks, chopped and pitched to your tempo, play with two synthesized kits. Generate patterns in 19 styles, switch four scenes on the bar, and perform with 11 one-key tricks: stutter, roll, reverse, drop and more.
License: GPL-3.0
URL: https://github.com/drophlex/pulsar-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/pulsar-1.8.2-pz3.fwsc

%description
A drum machine for broken beats. Three real breaks, chopped and pitched to your tempo, play with two synthesized kits. Generate patterns in 19 styles, switch four scenes on the bar, and perform with 11 one-key tricks: stutter, roll, reverse, drop and more.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.8.2-1.pz3
- update to Wed Dec 30 2026-1