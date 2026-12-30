# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Quietude.webp

Name: fm1-Quietude
Version: 1.0
Release: 1%{?dist}
Summary: A white noise machine that makes its sound live, so there is no loop to repeat: white, pink and brown noise, ten textures (rain, sea, wind, fan, fire, stream, womb, train, crickets, thunder), tone, width, scenes, a sleep timer and a gentle wake-up. The screen shows a spectrum and quiet animations.
License: GPL-3.0
URL: https://github.com/tongatron/quietude
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/quietude-1.0.fwsc

%description
A white noise machine that makes its sound live, so there is no loop to repeat: white, pink and brown noise, ten textures (rain, sea, wind, fan, fire, stream, womb, train, crickets, thunder), tone, width, scenes, a sleep timer and a gentle wake-up. The screen shows a spectrum and quiet animations.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Wed Dec 30 2026-1