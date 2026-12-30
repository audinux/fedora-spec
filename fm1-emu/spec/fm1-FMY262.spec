# Status: active
# Tag: Firmware, Tracker
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FMY262.webp

Name: fm1-FMY262
Version: 0.8.3
Release: 1%{?dist}
Summary: An OPL3 (YMF262) chip tracker in the spirit of Adlib Tracker II: 20 tracks on 18 FM voices with 4-op and percussion modes, AT2 effects, arpeggio and vibrato tables, FM register macros, a waveform view and four song slots. Imports Adlib Tracker II and RAD songs over USB.
License: GPL-2.0
URL: https://github.com/jpark-spec/fmy262
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fmy262-0.8.3.fwsc

%description
An OPL3 (YMF262) chip tracker in the spirit of Adlib Tracker II: 20 tracks on 18 FM voices with 4-op and percussion modes, AT2 effects, arpeggio and vibrato tables, FM register macros, a waveform view and four song slots. Imports Adlib Tracker II and RAD songs over USB.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.8.3-1
- update to Wed Dec 30 2026-1