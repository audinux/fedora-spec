# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-FM_Lab
Version: 1.4.0
Release: 1%{?dist}
Summary: A six-operator DX7-style FM synth made for learning FM: 8 voices, 32 algorithms, every parameter on a knob while notes sound, and screens that draw the algorithm, envelopes, scope and spectrum. 20 factory voices, 256 user slots.
License: GPL-3.0
URL: https://github.com/jsmith13/fm_lab
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fmlab-1.4.0.fwsc

%description
A six-operator DX7-style FM synth made for learning FM: 8 voices, 32 algorithms, every parameter on a knob while notes sound, and screens that draw the algorithm, envelopes, scope and spectrum. 20 factory voices, 256 user slots.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4.0-1
- update to Thu Dec 17 2026-1