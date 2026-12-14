# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-P-Vox
Version: 1.3p-7869-fm1
Release: 1%{?dist}
Summary: P-Vox for the M-VAVE FM-1: a Polivoks-style synth with a 64-step sequencer, ADSR amp envelope with its drawing and a live scope, and cutoff glide. The new 80s-style flash page, Polivoks-Flash-FM1-7869-v1.3p.html on the GitHub release, makes loading your own drum sounds easy: open it in Chrome with…
License: GPL-3.0
URL: https://github.com/HanzVolt/P-Vox
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/pvox-1.3p-7869-fm1.fwsc

%description
P-Vox for the M-VAVE FM-1: a Polivoks-style synth with a 64-step sequencer, ADSR amp envelope with its drawing and a live scope, and cutoff glide. The new 80s-style flash page, Polivoks-Flash-FM1-7869-v1.3p.html on the GitHub release, makes loading your own drum sounds easy: open it in Chrome with…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3p-7869-fm1-1
- update to Mon Dec 14 2026-1