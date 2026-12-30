# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FMPC3000.webp

Name: fm1-FMPC3000
Version: 0.1.1
Release: 1%{?dist}
Summary: A four-sample lo-fi sampler for the FM-1 with MPC3000-style swing. Load four samples, chop them on the device or in the web editor, put a chop on every step and give any step its own sound with parameter locks: tune, cut, decay, distortion, pan, reverb. Open source, built on Hortator.
License: GPL-3.0
URL: https://github.com/jazzyrhythmer/fmpc3000
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fmpc3000-0.1.1+89706825.fwsc

%description
A four-sample lo-fi sampler for the FM-1 with MPC3000-style swing. Load four samples, chop them on the device or in the web editor, put a chop on every step and give any step its own sound with parameter locks: tune, cut, decay, distortion, pan, reverb. Open source, built on Hortator.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.1-1
- update to Wed Dec 30 2026-1