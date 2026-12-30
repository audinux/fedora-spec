# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FMM-O___.webp

Name: fm1-FMM-O___
Version: 0.1.8
Release: 1%{?dist}
Summary: An always-on drone instrument for the FM-1 in the doom-metal tradition: a chord stack that sustains until you change it, a separate sustaining solo, real recorded attacks, measured cabinet impulses, and slow generative drift so a held chord never sits still.
License: MPL-2.0
URL: https://github.com/Tower0fSilence/FMM-O-
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fmmo-0.1.8.fwsc

%description
An always-on drone instrument for the FM-1 in the doom-metal tradition: a chord stack that sustains until you change it, a separate sustaining solo, real recorded attacks, measured cabinet impulses, and slow generative drift so a held chord never sits still.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.8-1
- update to Wed Dec 30 2026-1