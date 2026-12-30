# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FIKH-S.webp

Name: fm1-FIKH-S
Version: 0.5.0
Release: 1%{?dist}
Summary: Experimental synthesis after the Forge TME VHIKK X: twenty-two algorithms in three banks for drones, basses, textures and strange radios through a FIELD filter into a metallic DUNGEON or a diffuse REFLEKTA delay with a frequency shifter in its feedback. WARP, SPAN, MORPH, FUSE, SEED, SCAN, TIME…
License: MPL-2.0
URL: https://github.com/swtdr34mz-afk/FIKH-S
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fikhs-0.5.0.fwsc

%description
Experimental synthesis after the Forge TME VHIKK X: twenty-two algorithms in three banks for drones, basses, textures and strange radios through a FIELD filter into a metallic DUNGEON or a diffuse REFLEKTA delay with a frequency shifter in its feedback. WARP, SPAN, MORPH, FUSE, SEED, SCAN, TIME…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.5.0-1
- update to Wed Dec 30 2026-1