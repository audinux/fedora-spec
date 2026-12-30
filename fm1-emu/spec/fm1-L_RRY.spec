# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-L_RRY.webp

Name: fm1-L_RRY
Version: 0.3.3
Release: 1.beta%{?dist}
Summary: A stereo-field morphing synth. Five sources, two filters and two stereo dirt stages, each with its own pan, in 9 filter routings. True stereo chorus, delay and reverb keep every sound where it sits. A morph glides between two versions of every patch. 12-slot mod matrix. Best with headphones.
License: GPL-3.0
URL: https://github.com/oscillr/LRRY
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/lrry-0.3.3-beta.fwsc

%description
A stereo-field morphing synth. Five sources, two filters and two stereo dirt stages, each with its own pan, in 9 filter routings. True stereo chorus, delay and reverb keep every sound where it sits. A morph glides between two versions of every patch. 12-slot mod matrix. Best with headphones.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3.3-1.beta
- update to Wed Dec 30 2026-1