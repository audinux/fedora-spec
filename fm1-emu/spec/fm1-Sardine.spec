# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-Sardine.webp

Name: fm1-Sardine
Version: 1.0.6
Release: 1%{?dist}
Summary: Live club mixing for the FM-1: four layers (lead, chord, bass, drums) that play by themselves in 20 styles while you ride them live. Blend one style into the next, build with intros and break-build-drop arcs, edit steps or play a layer by hand. All synthesised but the piano.
License: GPL-3.0
URL: https://github.com/delirioux/sardine
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/sardine-1.0.6.fwsc

%description
Live club mixing for the FM-1: four layers (lead, chord, bass, drums) that play by themselves in 20 styles while you ride them live. Blend one style into the next, build with intros and break-build-drop arcs, edit steps or play a layer by hand. All synthesised but the piano.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.6-1
- update to Thu Dec 17 2026-1