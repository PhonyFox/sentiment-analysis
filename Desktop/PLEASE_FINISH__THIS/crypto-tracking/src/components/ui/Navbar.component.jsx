import React, {useRef} from "react";
import './Navbar.css'

import { Link } from "react-router-dom";
import { FaCoins } from "react-icons/fa";

const NavbarComponent = () => {
    const btnToggleRef = useRef();
    const toggleMenu = () => {
        btnToggleRef.current.click();
    }
    return (
        <nav className="navbar navbar-expand-lg bg-body-tertiary">
            <div className="container-fluid">
                <div>
                    <FaCoins className="navbar-logo"/>
                    <span className="navbar-logo-text">Crypto Tracking</span>
                </div>

                <button
                    className="navbar-toggler"
                    type="button"
                    data-bs-toggle="collapse"
                    data-bs-target="#navbarNavAltMarkup"
                    aria-controls="navbarNavAltMarkup"
                    aria-expanded="false"
                    aria-label="Toggle navigation"
                    ref={btnToggleRef}
                >
                    <span className="navbar-toggler-icon"></span>
                </button>

                <div className="collapse navbar-collapse" id="navbarNavAltMarkup">
                    <ul className="navbar-nav">
                        <li onClick={toggleMenu}><Link className="nav-link active" aria-current="page" to="/">Home</Link></li>
                        <li onClick={toggleMenu}><Link className="nav-link" to="/faq">FAQ</Link></li>
                        <li onClick={toggleMenu}><Link className="nav-link" to="/about-us">About Us</Link></li>
                        <li onClick={toggleMenu}><Link className="nav-link" to="/contact-us">Contact Us</Link></li>
                    </ul>
                </div>
            </div>
        </nav>
    );
};

export default NavbarComponent;
