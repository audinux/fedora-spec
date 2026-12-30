# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-BIG_SCREEN_SFX.webp

Name: fm1-BIG_SCREEN_SFX
Version: 1.0.0
Release: 1%{?dist}
Summary: Sound effects for people making movies. 224 sounds in 14 banks, from footsteps and doors to animals, weather, sci-fi and explosions, each synthesised as it plays so no two hits are alike, with a picture of every sound. Spaces, slow-mo, flyby, a slate, a cue recorder and a step sequencer.
License: MIT
URL: https://github.com/pfkellogg/fm1-sfx
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/bigscreensfx-1.0.0.fwsc

%description
Sound effects for people making movies. 224 sounds in 14 banks, from footsteps and doors to animals, weather, sci-fi and explosions, each synthesised as it plays so no two hits are alike, with a picture of every sound. Spaces, slow-mo, flyby, a slate, a cue recorder and a step sequencer.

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