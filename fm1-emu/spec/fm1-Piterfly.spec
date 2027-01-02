# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Piterfly.webp

Name: fm1-Piterfly
Version: 1.3.0
Release: 1%{?dist}
Summary: A groovebox OS for M-VAVE FM-1, built on SLOOP and Felucca: six synths plus two independent drum tracks, 24 patterns, 128 SONG positions and up to eight named songs in 352 KiB shared storage. Save/load from a list, delete and export songs to a computer. Start an empty working song with REC twice…
License: GPL-3.0
URL: https://github.com/piotrwozniak/piterfly
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/piterfly-1.3.0.fwsc

%description
A groovebox OS for M-VAVE FM-1, built on SLOOP and Felucca: six synths plus two independent drum tracks, 24 patterns, 128 SONG positions and up to eight named songs in 352 KiB shared storage. Save/load from a list, delete and export songs to a computer. Start an empty working song with REC twice…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 1.3.0-1
- update to Sat Jan 02 2027-1