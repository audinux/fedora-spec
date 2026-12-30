# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FM-1_Multiverse.webp

Name: fm1-FM-1_Multiverse
Version: 1.0.0
Release: 1%{?dist}
Summary: Ten FM-1 Multiverse instruments in one firmware. At power-on pick K-Tea, Maradonna, Manhattan, Maestr0, Wa-Tur, G0 Han, Melt with Miami, C0D3 4H, Mo Art Feud or BoleTE. Each keeps its own sound engine, visuals, controls and saves.
License: GPL-3.0
URL: https://github.com/matiasg-rgb/fm1-multiverse-combined
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fm1multiverse-1.0.0.fwsc

%description
Ten FM-1 Multiverse instruments in one firmware. At power-on pick K-Tea, Maradonna, Manhattan, Maestr0, Wa-Tur, G0 Han, Melt with Miami, C0D3 4H, Mo Art Feud or BoleTE. Each keeps its own sound engine, visuals, controls and saves.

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