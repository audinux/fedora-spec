# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-AFTERBURNER.webp

Name: fm1-AFTERBURNER
Version: 0.9.1
Release: 1%{?dist}
Summary: A six-part Strudel groovebox. Split steps, alternate notes, write a rhythm for each drum and move the arrangement through chord changes. Map four knobs to live effects. Back up first. Switching through stock V15 can erase projects, patterns and user samples.
License: GPL-3.0
URL: https://github.com/kink80/afterburner-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/afterburner-0.9.1.fwsc

%description
A six-part Strudel groovebox. Split steps, alternate notes, write a rhythm for each drum and move the arrangement through chord changes. Map four knobs to live effects. Back up first. Switching through stock V15 can erase projects, patterns and user samples.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.1-1
- update to Wed Dec 30 2026-1