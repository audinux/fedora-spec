# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-FoMni
Version: 0.5.1
Release: 1%{?dist}
Summary: A chord harp inspired by the Omnichord: strum the white keys, pick chords on the black ones.
License: GPL-3.0
URL: https://github.com/charlesvestal/fm1-fomni
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fomni-0.5.1.fwsc

%description
A chord harp inspired by the Omnichord: strum the white keys, pick chords on the black ones.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 0.5.1-1
- update to Mon Dec 14 2026-1