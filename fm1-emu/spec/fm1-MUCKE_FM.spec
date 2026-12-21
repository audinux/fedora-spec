# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer

Name: fm1-MUCKE_FM
Version: 0.8.10
Release: 1%{?dist}
Summary: A live groovebox firmware built on Fune: four tracks, each with its own engine (FM, a DFAM-style drum voice, a bass, a percussion kit, a pad synth), up to 16 steps a track, scenes, a live mode, 16 live effects and a style dice from techno to dub.
License: MPL-2.0
URL: https://github.com/marcvannuffel/MuckeFM
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/muckefm-0.8.10.fwsc

%description
A live groovebox firmware built on Fune: four tracks, each with its own engine (FM, a DFAM-style drum voice, a bass, a percussion kit, a pad synth), up to 16 steps a track, scenes, a live mode, 16 live effects and a style dice from techno to dub.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 21 2026 Yann Collette <ycollette.nospam@free.fr> - 0.8.10-1
- update to Mon Dec 21 2026-1