# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Dusk__and__Dawn.webp

Name: fm1-Dusk__and__Dawn
Version: 1.0.0
Release: 1%{?dist}
Summary: Generative ambient melancholic lullaby instrument that plays itself: 12 worlds, 24 original voices, gentle key-seeded morphing, tight ambient controls, 3-page cathedral/tape FX, controllable time, and a 10-phase Dawn/Noon/Dusk journey across 4 biomes. Both flash chips.
License: MPL-2.0
URL: https://github.com/Xuneza/dusk-and-dawn-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/duskanddawn-1.0.0.fwsc

%description
Generative ambient melancholic lullaby instrument that plays itself: 12 worlds, 24 original voices, gentle key-seeded morphing, tight ambient controls, 3-page cathedral/tape FX, controllable time, and a 10-phase Dawn/Noon/Dusk journey across 4 biomes. Both flash chips.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1
- update to Wed Dec 30 2026-1