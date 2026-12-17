# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-GRAIN_PIANO.webp

Name: fm1-GRAIN_PIANO
Version: 1.6.0
Release: 1%{?dist}
Summary: A granular grand piano: the Salamander grand broken into grains. 8 presets with two macros each, smart HOLD, backwards grains, halos, textures (rain, vinyl, sea), MEMORY, PULSE, key pressure and 15 scales, some between the keys.
License: GPL-3.0
URL: https://github.com/swtdr34mz-afk/GRAIN_PIANO
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/grainpiano-1.6.0.fwsc

%description
A granular grand piano: the Salamander grand broken into grains. 8 presets with two macros each, smart HOLD, backwards grains, halos, textures (rain, vinyl, sea), MEMORY, PULSE, key pressure and 15 scales, some between the keys.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.6.0-1
- update to Thu Dec 17 2026-1