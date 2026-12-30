# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-AFFINE.png

Name: fm1-AFFINE
Version: 0.3
Release: 1%{?dist}
Summary: A PS1-era jungle break chopper: royalty-free Amens in sixteen slices on the keys, twenty-two effects held on the black keys in two rows (rolls, reverse, vinyl break, freeze, stutter, tape stop, wash), and an era sound chip's reverbs, codec grit, bit crush and redux.
License: MPL-2.0
URL: https://github.com/InigoHernandez/affine
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/affine-0.3.fwsc

%description
A PS1-era jungle break chopper: royalty-free Amens in sixteen slices on the keys, twenty-two effects held on the black keys in two rows (rolls, reverse, vinyl break, freeze, stutter, tape stop, wash), and an era sound chip's reverbs, codec grit, bit crush and redux.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3-1
- update to Wed Dec 30 2026-1