# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Tessera_Synth.webp

Name: fm1-Tessera_Synth
Version: 3.7.8
Release: 1%{?dist}
Summary: Composing through systems on the FM-1. Thirteen generators, your own steps, or a phrase you play on the keys make parts that follow, answer and share one harmony. Sections, entries and a shape for the whole piece let a project unfold over minutes or hours. Play it by hand, or let it play.
License: GPL-3.0
URL: https://github.com/Rastapopolix/tessera
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/tessera-3.7.8.fwsc

%description
Composing through systems on the FM-1. Thirteen generators, your own steps, or a phrase you play on the keys make parts that follow, answer and share one harmony. Sections, entries and a shape for the whole piece let a project unfold over minutes or hours. Play it by hand, or let it play.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 3.7.8-1
- update to Wed Dec 30 2026-1