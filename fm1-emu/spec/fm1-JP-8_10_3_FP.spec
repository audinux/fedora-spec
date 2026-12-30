# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-JP-8_10_3_FP.webp

Name: fm1-JP-8_10_3_FP
Version: 3.2.1
Release: 1.hub%{?dist}
Summary: A M-vance / JT-80x0 variant for the M-VAVE FM-1. Fingered portamento glides between overlapping notes in MONO or UNISON, while detached notes start directly at pitch.
License: GPL-3.0
URL: https://github.com/vincenzzograpelli-cell/fm1-fingered-portamento
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/jp8103fp-3.2.1-hub.fwsc

%description
A M-vance / JT-80x0 variant for the M-VAVE FM-1. Fingered portamento glides between overlapping notes in MONO or UNISON, while detached notes start directly at pitch.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 3.2.1-1.hub
- update to Wed Dec 30 2026-1