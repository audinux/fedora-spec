# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-Helios.webp

Name: fm1-Helios
Version: 1.1
Release: 1%{?dist}
Summary: A two-note paraphonic synth for the M-VAVE FM-1, inspired by the Dreadbox Erebus. Two drifting oscillators with independent glide collide in a shared saturation stage before the filter. Add bite with cross-modulation and filter FM, then send the tape-style echo into self-oscillation.
License: GPL-3.0
URL: https://github.com/starmojo/Helios
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/helios-1.1.fwsc

%description
A two-note paraphonic synth for the M-VAVE FM-1, inspired by the Dreadbox Erebus. Two drifting oscillators with independent glide collide in a shared saturation stage before the filter. Add bite with cross-modulation and filter FM, then send the tape-style echo into self-oscillation.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1-1
- update to Thu Dec 17 2026-1