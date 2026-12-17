# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-Evenkeel_FM1.webp

Name: fm1-Evenkeel_FM1
Version: 0.9.18
Release: 1%{?dist}
Summary: A six-operator FM and sample synth for the FM-1: FM and sample voices, multis and effects, model synths (analog, morph, drums and more), filter and mix pages and a hold, TRS and USB-keyboard MIDI in, and a large-type view, all edited on the FM-1's own keys and screen.
License: AGPL-3.0
URL: https://github.com/BestChickCorea/evenkeel-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/evenkeelfm1-0.9.18.fwsc

%description
A six-operator FM and sample synth for the FM-1: FM and sample voices, multis and effects, model synths (analog, morph, drums and more), filter and mix pages and a hold, TRS and USB-keyboard MIDI in, and a large-type view, all edited on the FM-1's own keys and screen.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.18-1
- update to Thu Dec 17 2026-1