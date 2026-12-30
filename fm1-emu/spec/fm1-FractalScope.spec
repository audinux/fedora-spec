# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FractalScope.webp

Name: fm1-FractalScope
Version: 3.1
Release: 1%{?dist}
Summary: Fractal synthesis: four instruments, one per slot. Each synth voice has three oscillators, each a window onto a fractal you zoom and pan, a basic shape, a hand-drawn wave, a plucked string or a chaos attractor. The fourth slot is a drum machine with fractal and Euclidean rhythms.
License: MPL-2.0
URL: https://github.com/bitmat1/FractalScope
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fractalscope-3.1.fwsc

%description
Fractal synthesis: four instruments, one per slot. Each synth voice has three oscillators, each a window onto a fractal you zoom and pan, a basic shape, a hand-drawn wave, a plucked string or a chaos attractor. The fourth slot is a drum machine with fractal and Euclidean rhythms.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 3.1-1
- update to Wed Dec 30 2026-1