# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-DRIFT_STATE.webp

Name: fm1-DRIFT_STATE
Version: 1.0.0
Release: 1.rc50%{?dist}
Summary: A six-engine synthesizer with 224 factory presets, immersive effects and generative sequencing. Explore live scale quantization, swing, per-step probability and melodic and rhythmic mutation through a monochrome interface.
License: GPL-3.0
URL: https://github.com/signalstate-studio/drift-state-public
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/driftstate-1.0.0-rc50.fwsc

%description
A six-engine synthesizer with 224 factory presets, immersive effects and generative sequencing. Explore live scale quantization, swing, per-step probability and melodic and rhythmic mutation through a monochrome interface.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1.rc50
- update to Wed Dec 30 2026-1