# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-PERF-1.png

Name: fm1-PERF-1
Version: 2.0.0
Release: 1%{?dist}
Summary: Press PLAY and PERF-1 writes a whole song. Ride the acid filter, trigger a breakdown and call the drop. Keep a favourite take or play a new one. Choose from 230 pieces across 23 genres and let Mix Set blend them into a live set.
License: GPL-3.0
URL: https://github.com/deamonSLINKY/PERF-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/perf1-2.0.0.fwsc

%description
Press PLAY and PERF-1 writes a whole song. Ride the acid filter, trigger a breakdown and call the drop. Keep a favourite take or play a new one. Choose from 230 pieces across 23 genres and let Mix Set blend them into a live set.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 2.0.0-1
- update to Sat Jan 02 2027-1