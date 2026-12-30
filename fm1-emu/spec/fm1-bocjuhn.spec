# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-bocjuhn.webp

Name: fm1-bocjuhn
Version: 1.0.0
Release: 1.rc10%{?dist}
Summary: A six-track instrument for sound exploration and live layering. Eight engines span FM, acid bass, textures and hybrid drums. Shape sounds with granular processing, filters and effects; record free loops, build sequences, add automatic accompaniment and morph between snapshots. Based on Tonitor.
License: GPL-3.0
URL: https://github.com/IanP06/bocjuhn
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/bocjuhn-1.0.0-rc10.fwsc

%description
A six-track instrument for sound exploration and live layering. Eight engines span FM, acid bass, textures and hybrid drums. Shape sounds with granular processing, filters and effects; record free loops, build sequences, add automatic accompaniment and morph between snapshots. Based on Tonitor.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1.rc10
- update to Wed Dec 30 2026-1