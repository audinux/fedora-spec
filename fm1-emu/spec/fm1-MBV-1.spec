# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-MBV-1.webp

Name: fm1-MBV-1
Version: 1.1.0
Release: 1%{?dist}
Summary: A six-track shoegaze groovebox for the FM-1. Record loops, arrange songs and route individual parts through six pedals. Includes 256 sounds, 36 drum kits and 32 editable songs. UPDATE: The sound engine has been reworked, and every page now has built-in help.
License: GPL-3.0
URL: https://github.com/krachmaninoff/MBV-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/mbv1-1.1.0.fwsc

%description
A six-track shoegaze groovebox for the FM-1. Record loops, arrange songs and route individual parts through six pedals. Includes 256 sounds, 36 drum kits and 32 editable songs. UPDATE: The sound engine has been reworked, and every page now has built-in help.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 1.1.0-1
- update to Sat Jan 02 2027-1