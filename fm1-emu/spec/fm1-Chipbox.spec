# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Chipbox.webp

Name: fm1-Chipbox
Version: 1.7.0
Release: 1.signatureshowcase%{?dist}
Summary: A ultra-refined Chiptune music editor, featuring over 35 classic chips such as NES, Gameboy, heck even the Sunsoft 5B! Pages with their own meter, tempo and glide, so waltzes and 7/8 grooves are easy. Gimmick fans rejoice!
License: GPL-3.0
URL: https://github.com/pbarilla/chipbox
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/chipbox-1.7.0-signatureshowcase.fwsc

%description
A ultra-refined Chiptune music editor, featuring over 35 classic chips such as NES, Gameboy, heck even the Sunsoft 5B! Pages with their own meter, tempo and glide, so waltzes and 7/8 grooves are easy. Gimmick fans rejoice!

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.7.0-1.signatureshowcase
- update to Wed Dec 30 2026-1