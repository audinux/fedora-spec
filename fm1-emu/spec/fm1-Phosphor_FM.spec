# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Phosphor_FM.webp

Name: fm1-Phosphor_FM
Version: 1.1.0
Release: 1%{?dist}
Summary: A VIDEO synthesizer: no sound of its own, only pictures. Inspired by 1970s analog video synths (Rutt-Etra), it draws a simulated electron beam on a phosphor tube, played with keys and knobs, optionally moved by audio over USB. Eight scenes, live video effects, HD page that records video.
License: GPL-3.0
URL: https://github.com/PerplexOn/phosphor-fm
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/phosphorfm-1.1.0.fwsc

%description
A VIDEO synthesizer: no sound of its own, only pictures. Inspired by 1970s analog video synths (Rutt-Etra), it draws a simulated electron beam on a phosphor tube, played with keys and knobs, optionally moved by audio over USB. Eight scenes, live video effects, HD page that records video.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.0-1
- update to Wed Dec 30 2026-1