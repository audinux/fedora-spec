# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Riyaz.webp

Name: fm1-Riyaz
Version: 1.0
Release: 1%{?dist}
Summary: An accompanist for Indian classical music: a tabla with 15 taals that builds up and lands tihais on sam, two tanpuras with jawari you can shape, and a shruti box, all tuned to your Sa. The whole cycle turns on screen, so you never lose sam. The tabla plays real recordings.
License: GPL-3.0
URL: https://github.com/adithya-badidey/fm1-riyaz
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/riyaz-1.0.fwsc

%description
An accompanist for Indian classical music: a tabla with 15 taals that builds up and lands tihais on sam, two tanpuras with jawari you can shape, and a shruti box, all tuned to your Sa. The whole cycle turns on screen, so you never lose sam. The tabla plays real recordings.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Sat Jan 02 2027-1