# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-MOONDNB.webp

Name: fm1-MOONDNB
Version: 2.1.0
Release: 1%{?dist}
Summary: Drum & Bass, Jungle & Neurofunk groovebox firmware for M-VAVE FM-1 (FM-1_709) with 4 tracks (Amen/Two-Step Breaks, Reese/808 Bass, Liquid Chords, Neuro/FX), 72 presets, 27-key CHOP slicer, and 16-bar Club Drop Auto-Mix.
License: GPL-3.0
URL: https://github.com/guilhermeprimata/moondnb
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/moondnb-2.1.0.fwsc

%description
Drum & Bass, Jungle & Neurofunk groovebox firmware for M-VAVE FM-1 (FM-1_709) with 4 tracks (Amen/Two-Step Breaks, Reese/808 Bass, Liquid Chords, Neuro/FX), 72 presets, 27-key CHOP slicer, and 16-bar Club Drop Auto-Mix.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.0-1
- update to Wed Dec 30 2026-1