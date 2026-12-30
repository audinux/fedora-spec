# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Sunset_Driver.webp

Name: fm1-Sunset_Driver
Version: 0.2
Release: 1%{?dist}
Summary: A generative drive into the sunset: a pixel-art car cruises toward the horizon and everything on the road plays music. Fence posts are drums, flowers ring bells, mountains shape the pads and the sun sets the mood.
License: MPL-2.0
URL: https://github.com/Judiction/FM-Sunset-Driver
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/sunsetdriver-0.2.fwsc

%description
A generative drive into the sunset: a pixel-art car cruises toward the horizon and everything on the road plays music. Fence posts are drums, flowers ring bells, mountains shape the pads and the sun sets the mood.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2-1
- update to Wed Dec 30 2026-1