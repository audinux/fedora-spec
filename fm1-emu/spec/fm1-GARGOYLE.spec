# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-GARGOYLE.webp

Name: fm1-GARGOYLE
Version: 0.2.0
Release: 1%{?dist}
Summary: An 8-bit drone synth in a dungeon: 16 algorithms from the old sound chips (NES, Game Boy, C64, Atari POKEY, AdLib, PC speaker), one knob per parameter (CURSE, HORDE, RUNE, ALCHEMY, an 8-bit echo, TORCH, BITS, AGE), WRATH as a live macro, a GROOVE of chiptune dungeon noises, a monster on every page.
License: MPL-2.0
URL: https://github.com/swtdr34mz-afk/GARGOYLE
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/gargoyle-0.2.0.fwsc

%description
An 8-bit drone synth in a dungeon: 16 algorithms from the old sound chips (NES, Game Boy, C64, Atari POKEY, AdLib, PC speaker), one knob per parameter (CURSE, HORDE, RUNE, ALCHEMY, an 8-bit echo, TORCH, BITS, AGE), WRATH as a live macro, a GROOVE of chiptune dungeon noises, a monster on every page.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.0-1
- update to Wed Dec 30 2026-1