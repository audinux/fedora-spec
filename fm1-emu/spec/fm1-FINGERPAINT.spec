# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FINGERPAINT.webp

Name: fm1-FINGERPAINT
Version: 1.4
Release: 1%{?dist}
Summary: A synth for your fingers on the FM-1, played from a ROLI Lightpad over Bluetooth or USB: four parts loop every press, slide and glide, 30 wavetable sounds, a FIELD of painted notes plays on in the order you played, 16 punch-in effects and dice you can keep.
License: MIT
URL: https://github.com/ewlusky/fingerpaint-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fingerpaint-1.4.fwsc

%description
A synth for your fingers on the FM-1, played from a ROLI Lightpad over Bluetooth or USB: four parts loop every press, slide and glide, 30 wavetable sounds, a FIELD of painted notes plays on in the order you played, 16 punch-in effects and dice you can keep.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4-1
- update to Wed Dec 30 2026-1