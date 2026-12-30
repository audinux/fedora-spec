# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-DFD_ACID_ENGINE.webp

Name: fm1-DFD_ACID_ENGINE
Version: 1.8.2
Release: 1.da2.r14%{?dist}
Summary: A pocket acid synth with squelching basslines and five drum grooves. Press PLAY, shape the sound with cutoff and resonance, and generate new riffs with OCT+. Explore 16 styles and 19 sounds, from acid house to dirty electro.
License: GPL-3.0
URL: https://github.com/drophlex/DFD-ACID-ENGINE
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/dfdacidengine-1.8.2-da2-r14.fwsc

%description
A pocket acid synth with squelching basslines and five drum grooves. Press PLAY, shape the sound with cutoff and resonance, and generate new riffs with OCT+. Explore 16 styles and 19 sounds, from acid house to dirty electro.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.8.2-1.da2.r14
- update to Wed Dec 30 2026-1