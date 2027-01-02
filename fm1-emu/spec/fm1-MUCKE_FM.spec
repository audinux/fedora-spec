# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-MUCKE_FM.webp

Name: fm1-MUCKE_FM
Version: 0.9.6
Release: 1%{?dist}
Summary: The Song Factory: touch a key and the FM-1 plays a whole song, then each key shapes it. Play it, record it, save it. Five classics rebuilt, nothing sampled. Keeps your FM-1's original bootloader. The hub installs the firmware only: our own installer (see the README) adds the instruments and songs.
License: MPL-2.0
URL: https://github.com/marcvannuffel/MuckeFM
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/muckefm-0.9.6.fwsc

%description
The Song Factory: touch a key and the FM-1 plays a whole song, then each key shapes it. Play it, record it, save it. Five classics rebuilt, nothing sampled. Keeps your FM-1's original bootloader. The hub installs the firmware only: our own installer (see the README) adds the instruments and songs.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 0.9.6-1
- update to Sat Jan 02 2027-1