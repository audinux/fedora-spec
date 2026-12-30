# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-bgirl-fm1.webp

Name: fm1-bgirl-fm1
Version: 0.0.2
Release: 1%{?dist}
Summary: A six-track electro groovebox with a sample-fed vocoder and five synth patches shaped by sounds from our Roland SH-01A. The Hub install is firmware-only; the optional Miami vocal pack comes through the BGIRL web installer.
License: GPL-3.0
URL: https://github.com/track-forge/bgirl-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/bgirlfm1-0.0.2.fwsc

%description
A six-track electro groovebox with a sample-fed vocoder and five synth patches shaped by sounds from our Roland SH-01A. The Hub install is firmware-only; the optional Miami vocal pack comes through the BGIRL web installer.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.2-1
- update to Wed Dec 30 2026-1