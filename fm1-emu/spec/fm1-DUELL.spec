# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-DUELL.webp

Name: fm1-DUELL
Version: 1.7.3
Release: 1%{?dist}
Summary: Two synths at once on your FM-1: layer them, split the keys, or put one in each ear. Load DUELLGANGER and play 128 sounds inspired by famous synths and records. Then turn MORPH and hear each one become something else.
License: GPL-3.0
URL: https://github.com/oscillr/DUELL
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/duell-1.7.3.fwsc

%description
Two synths at once on your FM-1: layer them, split the keys, or put one in each ear. Load DUELLGANGER and play 128 sounds inspired by famous synths and records. Then turn MORPH and hear each one become something else.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 1.7.3-1
- update to Fri Jan 01 2027-1